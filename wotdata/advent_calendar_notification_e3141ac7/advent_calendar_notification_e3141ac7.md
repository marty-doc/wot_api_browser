# advent_calendar.notification runtime API

- Module: advent_calendar.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:00Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### advent_calendar.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME", 
    "AvailableDoorsView", 
    "DoorsAvailableListener", 
    "ProxyInjection", 
    "R", 
    "absolute_import", 
    "collectDoorsAvailableListener", 
    "decorators", 
    "listeners", 
    "registerAdventNotifications", 
    "registerGamefaceNotifications", 
    "registerNotificationsListeners"
  ]
}

### advent_calendar.notification.ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar.notification.AvailableDoorsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BACKGROUND_RESOURCE", 
    "_DESCRIPTION_RESOURCE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_adventController", 
    "_getEvents", 
    "_onClick", 
    "_update", 
    "rewardImagePath", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

### advent_calendar.notification.AvailableDoorsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.AvailableDoorsView"
}

### advent_calendar.notification.AvailableDoorsView._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.AvailableDoorsView"
}

### advent_calendar.notification.AvailableDoorsView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.AvailableDoorsView"
}

### advent_calendar.notification.AvailableDoorsView.rewardImagePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.AvailableDoorsView"
}

### advent_calendar.notification.AvailableDoorsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.notification.AvailableDoorsView"
}

### advent_calendar.notification.DoorsAvailableListener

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

### advent_calendar.notification.DoorsAvailableListener._cancelPopUpNotificationCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._createNotificationData

- Kind: method
- Signature: (self, savedData, priorityLevel, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._getDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._getFinalDayDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._getNotificationInfo

- Kind: method
- Signature: (self, availableDoorsAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._getNotificationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._isFirstDayPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._isLastDayPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._notifyOrRemoveOrDelay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._startFinalDayNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._stopFinalDayNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener._tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.DoorsAvailableListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener"
}

### advent_calendar.notification.ProxyInjection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.notification.collectDoorsAvailableListener

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.notification.registerAdventNotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.notification.registerGamefaceNotifications

- Kind: function
- Signature: (gamefaceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.notification.registerNotificationsListeners

- Kind: function
- Signature: (listenerClasses)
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

- advent_calendar.notification.AvailableDoorsView — DECLARES_METHOD → advent_calendar.notification.AvailableDoorsView._getEvents (Runtime class dictionary)
- advent_calendar.notification.AvailableDoorsView — DECLARES_METHOD → advent_calendar.notification.AvailableDoorsView._onClick (Runtime class dictionary)
- advent_calendar.notification.AvailableDoorsView — DECLARES_METHOD → advent_calendar.notification.AvailableDoorsView._update (Runtime class dictionary)
- advent_calendar.notification.AvailableDoorsView — DECLARES_PROPERTY → advent_calendar.notification.AvailableDoorsView.rewardImagePath (Runtime property descriptor)
- advent_calendar.notification.AvailableDoorsView — DECLARES_PROPERTY → advent_calendar.notification.AvailableDoorsView.viewModel (Runtime property descriptor)
- advent_calendar.notification.AvailableDoorsView — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._cancelPopUpNotificationCallback (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._createDecorator (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._createNotificationData (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._getDelay (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._getFinalDayDelta (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._getNotificationInfo (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._getNotificationName (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._isFirstDayPostEvent (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._isLastDayPostEvent (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._notifyOrRemoveOrDelay (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._startFinalDayNotifier (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._stopFinalDayNotifier (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener._tryNotify (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener.start (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar.notification.DoorsAvailableListener.stop (Runtime class dictionary)
- advent_calendar.notification.DoorsAvailableListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- advent_calendar.notification.ProxyInjection — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.notification — IMPORTS → advent_calendar.notification.decorators (Runtime module namespace reference)
- advent_calendar.notification — IMPORTS → advent_calendar.notification.listeners (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:21Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 25 relationships.
