# skeletons.gui.techtree_events runtime API

- Module: skeletons.gui.techtree_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:05Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### skeletons.gui.techtree_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Event", 
    "ITechTreeEventsListener", 
    "absolute_import"
  ]
}

### skeletons.gui.techtree_events.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### skeletons.gui.techtree_events.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.techtree_events.Event"
}

### skeletons.gui.techtree_events.ITechTreeEventsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "actions", 
    "fini", 
    "getActiveAction", 
    "getFinishTime", 
    "getNations", 
    "getTimeTillEnd", 
    "getUserName", 
    "getVehicles", 
    "hasActiveAction", 
    "init", 
    "onEventsUpdated", 
    "onSettingsChanged", 
    "setNationViewed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.techtree_events.ITechTreeEventsListener.actions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

### skeletons.gui.techtree_events.ITechTreeEventsListener.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

### skeletons.gui.techtree_events.ITechTreeEventsListener.getActiveAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

### skeletons.gui.techtree_events.ITechTreeEventsListener.getFinishTime

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

### skeletons.gui.techtree_events.ITechTreeEventsListener.getNations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

### skeletons.gui.techtree_events.ITechTreeEventsListener.getTimeTillEnd

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

### skeletons.gui.techtree_events.ITechTreeEventsListener.getUserName

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

### skeletons.gui.techtree_events.ITechTreeEventsListener.getVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

### skeletons.gui.techtree_events.ITechTreeEventsListener.hasActiveAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

### skeletons.gui.techtree_events.ITechTreeEventsListener.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

### skeletons.gui.techtree_events.ITechTreeEventsListener.setNationViewed

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.techtree_events.ITechTreeEventsListener"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.techtree_events.Event — DECLARES_METHOD → skeletons.gui.techtree_events.Event.clear (Runtime class dictionary)
- skeletons.gui.techtree_events.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- skeletons.gui.techtree_events.ITechTreeEventsListener — DECLARES_METHOD → skeletons.gui.techtree_events.ITechTreeEventsListener.fini (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener — DECLARES_METHOD → skeletons.gui.techtree_events.ITechTreeEventsListener.getActiveAction (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener — DECLARES_METHOD → skeletons.gui.techtree_events.ITechTreeEventsListener.getFinishTime (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener — DECLARES_METHOD → skeletons.gui.techtree_events.ITechTreeEventsListener.getNations (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener — DECLARES_METHOD → skeletons.gui.techtree_events.ITechTreeEventsListener.getTimeTillEnd (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener — DECLARES_METHOD → skeletons.gui.techtree_events.ITechTreeEventsListener.getUserName (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener — DECLARES_METHOD → skeletons.gui.techtree_events.ITechTreeEventsListener.getVehicles (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener — DECLARES_METHOD → skeletons.gui.techtree_events.ITechTreeEventsListener.hasActiveAction (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener — DECLARES_METHOD → skeletons.gui.techtree_events.ITechTreeEventsListener.init (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener — DECLARES_METHOD → skeletons.gui.techtree_events.ITechTreeEventsListener.setNationViewed (Runtime class dictionary)
- skeletons.gui.techtree_events.ITechTreeEventsListener — DECLARES_PROPERTY → skeletons.gui.techtree_events.ITechTreeEventsListener.actions (Runtime property descriptor)
- skeletons.gui.techtree_events.ITechTreeEventsListener — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:05Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.
