# advent_calendar_ho.notification.listeners runtime API

- Module: advent_calendar_ho.notification.listeners
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:05Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### advent_calendar_ho.notification.listeners

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 22, 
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
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._createNotificationData

- Kind: method
- Signature: (self, savedData, priorityLevel, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getFinalDayDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getNotificationInfo

- Kind: method
- Signature: (self, availableDoorsAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._getNotificationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._isFirstDayPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._isLastDayPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._notifyOrRemoveOrDelay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._startFinalDayNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._stopFinalDayNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener._tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.BaseDoorsAvailableListener"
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
  "attribute_count": 7, 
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
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.DoorsAvailableListener._getDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.DoorsAvailableListener._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.DoorsAvailableListener._getNotificationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.DoorsAvailableListener"
}

### advent_calendar_ho.notification.listeners.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 9, 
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
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.listeners.EventsHandler"
}

### advent_calendar_ho.notification.listeners.InitialNotificationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "callable": true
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

- 2026-12-12T22:37:26Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
