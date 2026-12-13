# gui.impl.lobby.crew.container_vews.personal_file.events runtime API

- Module: gui.impl.lobby.crew.container_vews.personal_file.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:31Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.personal_file.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BasePersonalCaseComponentViewEvents", 
    "PersonalFileComponentViewEvents"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.events.BasePersonalCaseComponentViewEvents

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

### gui.impl.lobby.crew.container_vews.personal_file.events.PersonalFileComponentViewEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_events.BasePersonalCaseComponentViewEvents"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.container_vews.personal_file.events.BasePersonalCaseComponentViewEvents — INHERITS → gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.events.PersonalFileComponentViewEvents — INHERITS → gui.impl.lobby.crew.container_vews.common.base_personal_case_events.BasePersonalCaseComponentViewEvents (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:46Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
