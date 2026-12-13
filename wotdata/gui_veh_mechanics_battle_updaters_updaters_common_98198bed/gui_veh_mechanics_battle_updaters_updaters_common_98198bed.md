# gui.veh_mechanics.battle.updaters.updaters_common runtime API

- Module: gui.veh_mechanics.battle.updaters.updaters_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:56Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.veh_mechanics.battle.updaters.updaters_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ClientEventsContainer", 
    "IViewUpdater", 
    "ViewUpdater", 
    "ViewUpdatersCollection", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_createLateEvent", 
    "_createTimeIntervalEvent", 
    "hasListeners"
  ], 
  "bases": [
    "events_container.EventsContainer", 
    "events_containers.common.containers.interfaces.IClientEventsContainer"
  ]
}

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer"
}

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer"
}

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createLateEvent

- Kind: method
- Signature: (self, lateCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer"
}

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createTimeIntervalEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer"
}

### gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer"
}

### gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "destroy", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
}

### gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
}

### gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
}

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "view"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
  ]
}

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater"
}

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater"
}

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection"
}

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection"
}

### gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.initialize

- Kind: method
- Signature: (self, updaters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer.hasListeners (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common.ClientEventsContainer — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdatersCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater.view (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.updaters_common — IMPORTS → typing (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.updaters_common — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:56Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 21 relationships.
