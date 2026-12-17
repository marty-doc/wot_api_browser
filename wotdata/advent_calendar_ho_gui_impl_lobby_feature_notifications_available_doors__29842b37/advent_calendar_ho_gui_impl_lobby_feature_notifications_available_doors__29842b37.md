# advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:13Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AvailableDoorsView", 
    "BaseAvailableDoorsView", 
    "R", 
    "absolute_import", 
    "backport"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView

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

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView.rewardImagePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView"
}

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView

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

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView", 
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

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView.rewardImagePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView"
}

### advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView.rewardImagePath (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView — INHERITS → advent_calendar.gui.impl.lobby.feature.notifications.available_doors_view.AvailableDoorsView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._onClick (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView._update (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView.rewardImagePath (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view.BaseAvailableDoorsView — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.notifications.available_doors_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:13Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
