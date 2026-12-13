# advent_calendar.gui.shared.advent_system_factory runtime API

- Module: advent_calendar.gui.shared.advent_system_factory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:20Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### advent_calendar.gui.shared.advent_system_factory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CALENDAR_WINDOW", 
    "CollectEventsManager", 
    "DOORS_AVAILABLE_LISTENER", 
    "PURCHASE_DIALOG_VIEW", 
    "QUEST_CALENDAR_FORMATTER", 
    "REWARD_WINDOW", 
    "absolute_import", 
    "collectCalendarWindow", 
    "collectDoorsAvailableListener", 
    "collectPurchaseDialogView", 
    "collectQuestRewardFormatter", 
    "collectRewardWindow", 
    "registerCalendarWindow", 
    "registerDoorsAvailableListener", 
    "registerPurchaseDialogView", 
    "registerQuestRewardFormatter", 
    "registerRewardWindow"
  ]
}

### advent_calendar.gui.shared.advent_system_factory.CALENDAR_WINDOW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.shared.advent_system_factory.CollectEventsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addListener", 
    "handleEvent", 
    "handlers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.addListener

- Kind: method
- Signature: (self, eventID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.advent_system_factory.CollectEventsManager"
}

### advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.handleEvent

- Kind: method
- Signature: (self, eventID, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.advent_system_factory.CollectEventsManager"
}

### advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.handlers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.advent_system_factory.CollectEventsManager"
}

### advent_calendar.gui.shared.advent_system_factory.DOORS_AVAILABLE_LISTENER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.shared.advent_system_factory.PURCHASE_DIALOG_VIEW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.shared.advent_system_factory.QUEST_CALENDAR_FORMATTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.shared.advent_system_factory.REWARD_WINDOW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.shared.advent_system_factory.collectCalendarWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.advent_system_factory.collectDoorsAvailableListener

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.advent_system_factory.collectPurchaseDialogView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.advent_system_factory.collectQuestRewardFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.advent_system_factory.collectRewardWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.advent_system_factory.registerCalendarWindow

- Kind: function
- Signature: (validator, windowCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.advent_system_factory.registerDoorsAvailableListener

- Kind: function
- Signature: (listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.advent_system_factory.registerPurchaseDialogView

- Kind: function
- Signature: (validator, viewCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.advent_system_factory.registerQuestRewardFormatter

- Kind: function
- Signature: (formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.advent_system_factory.registerRewardWindow

- Kind: function
- Signature: (validator, viewType)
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

- advent_calendar.gui.shared.advent_system_factory.CollectEventsManager — DECLARES_METHOD → advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.addListener (Runtime class dictionary)
- advent_calendar.gui.shared.advent_system_factory.CollectEventsManager — DECLARES_METHOD → advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.handleEvent (Runtime class dictionary)
- advent_calendar.gui.shared.advent_system_factory.CollectEventsManager — DECLARES_PROPERTY → advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.handlers (Runtime property descriptor)
- advent_calendar.gui.shared.advent_system_factory.CollectEventsManager — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:20Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 4 relationships.
