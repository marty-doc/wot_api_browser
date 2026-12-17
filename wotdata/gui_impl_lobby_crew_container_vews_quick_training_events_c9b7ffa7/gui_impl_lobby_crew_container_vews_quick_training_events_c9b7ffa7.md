# gui.impl.lobby.crew.container_vews.quick_training.events runtime API

- Module: gui.impl.lobby.crew.container_vews.quick_training.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:44Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.quick_training.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ComponentEventsBase", 
    "QuickTrainingViewEvents"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "debugEvents", 
    "events"
  ], 
  "bases": [
    "events_container.EventsContainer"
  ]
}

### gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/events.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase.events

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/events.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.quick_training.events.QuickTrainingViewEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.container_views.base.events.ComponentEventsBase"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase.debugEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase.events (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.events.QuickTrainingViewEvents — INHERITS → gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:44Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
