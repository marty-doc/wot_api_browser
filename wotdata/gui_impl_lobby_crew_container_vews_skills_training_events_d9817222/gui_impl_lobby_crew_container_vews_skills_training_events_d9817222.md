# gui.impl.lobby.crew.container_vews.skills_training.events runtime API

- Module: gui.impl.lobby.crew.container_vews.skills_training.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:56:11Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.skills_training.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ComponentEventsBase", 
    "SkillsTrainingComponentViewEvents"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training.events.ComponentEventsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "debugEvents", 
    "events"
  ], 
  "bases": [
    "events_container.EventsContainer"
  ]
}

### gui.impl.lobby.crew.container_vews.skills_training.events.ComponentEventsBase.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.events.ComponentEventsBase"
}

### gui.impl.lobby.crew.container_vews.skills_training.events.ComponentEventsBase.events

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.skills_training.events.ComponentEventsBase"
}

### gui.impl.lobby.crew.container_vews.skills_training.events.SkillsTrainingComponentViewEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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

- gui.impl.lobby.crew.container_vews.skills_training.events.ComponentEventsBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.events.ComponentEventsBase.debugEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.events.ComponentEventsBase — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.skills_training.events.ComponentEventsBase.events (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.skills_training.events.ComponentEventsBase — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.skills_training.events.SkillsTrainingComponentViewEvents — INHERITS → gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:11Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
