# advent_calendar_ho.notification runtime API

- Module: advent_calendar_ho.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:16Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### advent_calendar_ho.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AvailableDoorsView", 
    "DOORS_AVAILABLE_NOTIFICATION_NAME", 
    "DoorsAvailableListener", 
    "R", 
    "absolute_import", 
    "listeners", 
    "registerAdventNotifications", 
    "registerDoorsAvailableListener", 
    "registerGamefaceNotifications"
  ]
}

### advent_calendar_ho.notification.AvailableDoorsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BACKGROUND_RESOURCE", 
    "_DESCRIPTION_RESOURCE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "rewardImagePath"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView"
  ]
}

### advent_calendar_ho.notification.AvailableDoorsView.rewardImagePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.notification.AvailableDoorsView"
}

### advent_calendar_ho.notification.DOORS_AVAILABLE_NOTIFICATION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar_ho.notification.DoorsAvailableListener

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

### advent_calendar_ho.notification.DoorsAvailableListener._DoorsAvailableListener__onNotificationShown

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener", 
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

### advent_calendar_ho.notification.DoorsAvailableListener._getDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener", 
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

### advent_calendar_ho.notification.DoorsAvailableListener._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener", 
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

### advent_calendar_ho.notification.DoorsAvailableListener._getNotificationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener", 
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

### advent_calendar_ho.notification.registerAdventNotifications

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
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/notification/__init__.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.registerDoorsAvailableListener

- Kind: function
- Signature: (listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "listener"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/shared/advent_system_factory.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.notification.registerGamefaceNotifications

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar_ho.notification.AvailableDoorsView — DECLARES_PROPERTY → advent_calendar_ho.notification.AvailableDoorsView.rewardImagePath (Runtime property descriptor)
- advent_calendar_ho.notification.AvailableDoorsView — INHERITS → advent_calendar.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView (Runtime class __bases__)
- advent_calendar_ho.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.DoorsAvailableListener._DoorsAvailableListener__onNotificationShown (Runtime class dictionary)
- advent_calendar_ho.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.DoorsAvailableListener._getDelay (Runtime class dictionary)
- advent_calendar_ho.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.DoorsAvailableListener._getListeners (Runtime class dictionary)
- advent_calendar_ho.notification.DoorsAvailableListener — DECLARES_METHOD → advent_calendar_ho.notification.DoorsAvailableListener._getNotificationName (Runtime class dictionary)
- advent_calendar_ho.notification.DoorsAvailableListener — INHERITS → advent_calendar.notification.listeners.DoorsAvailableListener (Runtime class __bases__)
- advent_calendar_ho.notification.DoorsAvailableListener — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- advent_calendar_ho.notification — IMPORTS → advent_calendar_ho.notification.listeners (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:16Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
