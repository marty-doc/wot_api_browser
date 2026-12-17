# advent_calendar_ho.notification.listeners runtime API

- Module: advent_calendar_ho.notification.listeners
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:16Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### advent_calendar_ho.notification.listeners

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseDoorsAvailableListener", 
    "DOORS_AVAILABLE_NOTIFICATION_NAME", 
    "DoorsAvailableListener", 
    "EVENT_BUS_SCOPE", 
    "EventsHandler", 
    "InitialNotificationEvent", 
    "absolute_import", 
    "isHolidayOpsActive"
  ]
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener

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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._cancelPopUpNotificationCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._createNotificationData

- Kind: method
- Signature: (self, savedData, priorityLevel, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getFinalDayDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getNotificationInfo

- Kind: method
- Signature: (self, availableDoorsAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getNotificationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._isFirstDayPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._isLastDayPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._notifyOrRemoveOrDelay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._startFinalDayNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._stopFinalDayNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener", 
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

### advent_calendar_ho.notification.listeners.DOORS_AVAILABLE_NOTIFICATION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar_ho.notification.listeners.DoorsAvailableListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DoorsAvailableListener__onNotificationShown", 
    "_POPUP_NOTIFICATION_DELAY_WITH_HO", 
    "_getDelay", 
    "_getListeners", 
    "_getNotificationName"
  ], 
  "bases": [
    "advent_calendar.notification.listeners.DoorsAvailableListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

### advent_calendar_ho.notification.listeners.DoorsAvailableListener._DoorsAvailableListener__onNotificationShown

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/notification/listeners.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.listeners.DoorsAvailableListener._getDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/notification/listeners.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.listeners.DoorsAvailableListener._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/notification/listeners.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.listeners.DoorsAvailableListener._getNotificationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/notification/listeners.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.listeners.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.notification.listeners.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.notification.listeners.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.listeners.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.listeners.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.listeners.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.listeners.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.listeners.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.listeners.InitialNotificationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "INITIAL_NOTIFICATION_SHOWN"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### advent_calendar_ho.notification.listeners.isHolidayOpsActive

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._cancelPopUpNotificationCallback (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._createDecorator (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._createNotificationData (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getDelay (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getFinalDayDelta (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getNotificationInfo (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getNotificationName (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._isFirstDayPostEvent (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._isLastDayPostEvent (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._notifyOrRemoveOrDelay (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._startFinalDayNotifier (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._stopFinalDayNotifier (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._tryNotify (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener.start (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener.stop (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.DoorsAvailableListener._DoorsAvailableListener__onNotificationShown (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.DoorsAvailableListener._getDelay (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.DoorsAvailableListener._getListeners (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.listeners.DoorsAvailableListener._getNotificationName (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener — INHERITS → advent_calendar.notification.listeners.DoorsAvailableListener (Runtime class __bases__)
- advent_calendar_ho.notification.listeners.DoorsAvailableListener — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- advent_calendar_ho.notification.listeners.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.notification.listeners.EventsHandler — DECLARES_METHOD → advent_calendar_ho.notification.listeners.EventsHandler._getCallbacks (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.EventsHandler — DECLARES_METHOD → advent_calendar_ho.notification.listeners.EventsHandler._getEvents (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.EventsHandler — DECLARES_METHOD → advent_calendar_ho.notification.listeners.EventsHandler._getListeners (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.EventsHandler — DECLARES_METHOD → advent_calendar_ho.notification.listeners.EventsHandler._getRestrictions (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.EventsHandler — DECLARES_METHOD → advent_calendar_ho.notification.listeners.EventsHandler._subscribe (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.EventsHandler — DECLARES_METHOD → advent_calendar_ho.notification.listeners.EventsHandler._unsubscribe (Runtime class dictionary)
- advent_calendar_ho.notification.listeners.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.notification.listeners.InitialNotificationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:16Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
