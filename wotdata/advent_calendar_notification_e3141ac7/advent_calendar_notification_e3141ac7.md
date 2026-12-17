# advent_calendar.notification runtime API

- Module: advent_calendar.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:02Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### advent_calendar.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 12, 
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
  "owner_class": "advent_calendar.notification.AvailableDoorsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/notifications/available_doors_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.AvailableDoorsView._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.AvailableDoorsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/notifications/available_doors_view.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.AvailableDoorsView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.AvailableDoorsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/notifications/available_doors_view.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

### advent_calendar.notification.DoorsAvailableListener._cancelPopUpNotificationCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._createNotificationData

- Kind: method
- Signature: (self, savedData, priorityLevel, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._getDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._getFinalDayDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._getNotificationInfo

- Kind: method
- Signature: (self, availableDoorsAmount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._getNotificationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._isFirstDayPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._isLastDayPostEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._notifyOrRemoveOrDelay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._startFinalDayNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._stopFinalDayNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener._tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.DoorsAvailableListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.notification.DoorsAvailableListener", 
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

### advent_calendar.notification.ProxyInjection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/shared/advent_system_factory.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.registerAdventNotifications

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
    "filename": "advent_calendar/scripts/client/advent_calendar/notification/__init__.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.registerGamefaceNotifications

- Kind: function
- Signature: (gamefaceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gamefaceNotifications"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.notification.registerNotificationsListeners

- Kind: function
- Signature: (listenerClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "listenerClasses"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 411, 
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

- 2026-12-17T11:47:02Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 25 relationships.
