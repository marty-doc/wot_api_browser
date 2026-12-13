# advent_calendar_ho.notification runtime API

- Module: advent_calendar_ho.notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:26Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### advent_calendar_ho.notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "attribute_count": 10, 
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

### advent_calendar_ho.notification.DoorsAvailableListener._DoorsAvailableListener__onNotificationShown

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener"
}

### advent_calendar_ho.notification.DoorsAvailableListener._getDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener"
}

### advent_calendar_ho.notification.DoorsAvailableListener._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener"
}

### advent_calendar_ho.notification.DoorsAvailableListener._getNotificationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.notification.DoorsAvailableListener"
}

### advent_calendar_ho.notification.registerAdventNotifications

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.notification.registerDoorsAvailableListener

- Kind: function
- Signature: (listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.notification.registerGamefaceNotifications

- Kind: function
- Signature: (gamefaceNotifications)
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

- 2026-12-12T22:37:26Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
